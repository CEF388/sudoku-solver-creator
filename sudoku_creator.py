import numpy as np
import random
import matplotlib.pyplot as plt

# 🧠 Belirli bir hücreye sayı yerleştirmenin kurallarını kontrol et
def is_valid(board, row, col, num):
    # Satır kontrolü
    if num in board[row]:
        return False
    # Sütun kontrolü
    if num in board[:, col]:
        return False
    # 3x3 bölge kontrolü
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    if num in board[start_row:start_row+3, start_col:start_col+3]:
        return False
    return True

# 🎯 Boş bir Sudoku tahtasını geçerli şekilde doldurur
def fill_board(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                nums = list(range(1, 10))
                random.shuffle(nums)
                for num in nums:
                    if is_valid(board, i, j, num):
                        board[i][j] = num
                        if fill_board(board):
                            return True
                        board[i][j] = 0
                return False
    return True

# 🔧 Tamamen doldurulmuş sudoku tahtası oluştur
def create_full_sudoku():
    board = np.zeros((9, 9), dtype=int)
    fill_board(board)
    return board

# 🔲 Belirli sayıda hücreyi gizleyerek bulmaca oluştur
def remove_cells(board, num_holes=40):
    puzzle = board.copy()
    count = 0
    while count < num_holes:
        i, j = random.randint(0, 8), random.randint(0, 8)
        if puzzle[i][j] != 0:
            puzzle[i][j] = 0
            count += 1
    return puzzle

# 🖼️ Sudoku tahtasını görsel olarak PNG'ye kaydet
def show_sudoku(board, filename="sudoku.png"):
    fig, ax = plt.subplots()
    ax.set_axis_off()
    table = plt.table(
        cellText=np.where(board == 0, "", board),
        loc='center',
        cellLoc='center',
        colWidths=[0.1]*9
    )
    table.scale(1.2, 1.2)
    plt.savefig(filename)
    plt.close()
    print(f"\n🖼 Sudoku PNG olarak kaydedildi: {filename}")

# 🎬 Ana çalıştırma bloğu
if __name__ == "__main__":
    print("🔄 Sudoku tahtası oluşturuluyor...\n")
    full_board = create_full_sudoku()
    print("✅ Tam çözümlü Sudoku:\n", full_board)

    puzzle = remove_cells(full_board, num_holes=40)
    print("\n❓ Çözülmesi gereken Sudoku (boşluklar 0):\n", puzzle)

    show_sudoku(puzzle)

    # Puzzle'ı .npy formatında da kaydedelim (çözücü için kullanılabilir)
    np.save("example_input.npy", puzzle)
    print("\n💾 example_input.npy dosyası kaydedildi.")
