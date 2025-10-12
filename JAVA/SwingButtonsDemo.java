import java.awt.*;
import java.awt.event.*;
import javax.swing.*;

class SwingButtonsEasy extends JFrame implements ActionListener, ItemListener {
    JLabel label;
    JToggleButton toggle;
    JCheckBox cb1, cb2;
    JRadioButton r1, r2;

    SwingButtonsEasy() {
        setTitle("Swing Buttons Example");
        setSize(400, 300);
        setLayout(new FlowLayout());
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

        // 1. JButton
        JButton button = new JButton("Click Me");
        button.addActionListener(this);
        add(button);

        // 2. JToggleButton
        toggle = new JToggleButton("OFF");
        toggle.addItemListener(this);
        add(toggle);

        // 3. JCheckBox
        cb1 = new JCheckBox("Java");
        cb2 = new JCheckBox("Python");
        cb1.addItemListener(this);
        cb2.addItemListener(this);
        add(cb1);
        add(cb2);

        // 4. JRadioButton
        r1 = new JRadioButton("Male");
        r2 = new JRadioButton("Female");
        ButtonGroup bg = new ButtonGroup();
        bg.add(r1);
        bg.add(r2);
        r1.addActionListener(this);
        r2.addActionListener(this);
        add(r1);
        add(r2);

        // Label to show status
        label = new JLabel("Choose an option...");
        add(label);

        setVisible(true);
    }

    // Handle button click
    public void actionPerformed(ActionEvent e) {
        label.setText(e.getActionCommand() + " button clicked");
    }

    // Handle toggle and checkbox changes
    public void itemStateChanged(ItemEvent e) {
        if (e.getSource() == toggle) {
            if (toggle.isSelected())
                toggle.setText("ON");
            else
                toggle.setText("OFF");
        }
        label.setText("Selection changed");
    }

    public static void main(String[] args) {
        new SwingButtonsEasy();
    }
}
