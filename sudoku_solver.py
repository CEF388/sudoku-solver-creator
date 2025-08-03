import numpy as np
import matplotlib.pyplot as plt

# Aynı kontrol fonksiyonu, yeniden yazıyoruz
def is_valid(board, row, col, num):
    if num in board[row]:
        return False
    if num in board[:, col]:
        return False
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    if num in board[start_row:start_row+3, start_col:start_col+3]:
        return False
    return True

# Sudoku çözüm fonksiyonu (recursive backtracking)
def solve_sudoku(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                for num in range(1, 10):
                    if is_valid(board, i, j, num):
                        board[i][j] = num
                        if solve_sudoku(board):
                            return True
                        board[i][j] = 0
                return False
    return True

# Sudoku'yu PNG olarak dışa aktar
def show_solution(board, filename="solved_sudoku.png"):
    fig, ax = plt.subplots()
    ax.set_axis_off()
    table = plt.table(
        cellText=board,
        loc='center',
        cellLoc='center',
        colWidths=[0.1]*9
    )
    table.scale(1.2, 1.2)
    plt.savefig(filename)
    plt.close()
    print(f"\n🖼 Çözülmüş Sudoku görsel olarak kaydedildi: {filename}")

# Ana blok
if __name__ == "__main__":
    try:
        # .npy formatındaki Sudoku'yu yükle
        puzzle = np.load("example_input.npy")
        print("📥 Yüklenen Sudoku:\n", puzzle)

        solution = puzzle.copy()

        if solve_sudoku(solution):
            print("\n✅ Sudoku başarıyla çözüldü:\n", solution)
            show_solution(solution)
        else:
            print("❌ Bu Sudoku çözülemedi.")
    except FileNotFoundError:
        print("❗ 'example_input.npy' dosyası bulunamadı. Önce sudoku_creator.py'yi çalıştırmalısın.")
